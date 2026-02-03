import numpy as np
import math
from astropy import units as u
from astropy.constants import m_p, m_n, m_e
import hashlib
import json
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.spatial.transform import Rotation

@dataclass
class Particle:
    """Classe para representar partículas fundamentais"""
    particle_type: str  # 'electron', 'proton', 'neutron'
    position: np.ndarray
    velocity: np.ndarray
    spin: float
    entropy_state: float
    
    def to_dict(self):
        return {
            'type': self.particle_type,
            'position': self.position.tolist(),
            'velocity': self.velocity.tolist(),
            'spin': self.spin,
            'entropy_state': self.entropy_state
        }

@dataclass
class MacroObject:
    """Classe para objetos macroscópicos no cubo"""
    obj_type: str  # 'skyscraper', 'car', 'person'
    position: np.ndarray
    size: np.ndarray
    purpose: str
    fuel_type: str
    entropy_level: float
    octagonal_pattern: List[float]
    
    def to_dict(self):
        return {
            'type': self.obj_type,
            'position': self.position.tolist(),
            'size': self.size.tolist(),
            'purpose': self.purpose,
            'fuel_type': self.fuel_type,
            'entropy_level': self.entropy_level,
            'octagonal_pattern': self.octagonal_pattern
        }

class EntropyFocusC2:
    """Sistema C2 de criação de entropia por foco proposital"""
    
    def __init__(self, cube_size: float = 100.0, num_particles: int = 1000):
        self.cube_size = cube_size
        self.num_particles = num_particles
        self.particles = []
        self.macro_objects = []
        self.octagonal_estela = []
        self.unipotent_state = 0.0
        self.entropy_field = np.zeros((10, 10, 10))
        self.crypto_key = self._generate_crypto_key()
        
        # Constantes matemáticas octagonais
        self.OCT_POWER = [3, 6, 9]
        self.PHI = (1 + math.sqrt(5)) / 2  # Proporção áurea
        self.OCT_RATIO = math.sqrt(2)
        
    def _generate_crypto_key(self) -> str:
        """Gera chave criptográfica única baseada no tempo"""
        timestamp = datetime.now().isoformat()
        return hashlib.sha256(timestamp.encode()).hexdigest()[:32]
    
    def encrypt_report(self, data: dict) -> str:
        """Criptografa relatório usando chave do sistema"""
        import base64
        from cryptography.fernet import Fernet
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC  # CORREÇÃO
        
        salt = self.crypto_key[:16].encode()
        kdf = PBKDF2HMAC(  # CORREÇÃO
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(self.crypto_key.encode()))
        f = Fernet(key)
        
        json_data = json.dumps(data, indent=2)
        encrypted = f.encrypt(json_data.encode())
        return encrypted.decode()
    
    def initialize_particles(self):
        """Inicializa partículas no cubo com distribuição quântica"""
        particle_types = ['electron', 'proton', 'neutron']
        masses = {'electron': m_e.value, 'proton': m_p.value, 'neutron': m_n.value}
        
        for i in range(self.num_particles):
            p_type = np.random.choice(particle_types)
            
            # Posição com distribuição octagonal
            angle = (i * 2 * math.pi) / 8  # Octágono
            radius = self.cube_size * 0.4 * (1 + 0.1 * math.sin(i * self.PHI))
            
            x = radius * math.cos(angle) * math.sin(i * 0.1)
            y = radius * math.sin(angle) * math.cos(i * 0.1)
            z = radius * math.cos(i * 0.2)
            
            pos = np.array([x, y, z])
            
            # Velocidade baseada em estado quântico
            vel = np.random.randn(3) * 0.1 * (masses[p_type] ** -0.5)
            
            # Spin quântico
            spin = np.random.choice([-0.5, 0.5])
            
            # Estado de entropia inicial
            entropy_state = np.random.uniform(0, 0.1)
            
            self.particles.append(
                Particle(p_type, pos, vel, spin, entropy_state)
            )
    
    def initialize_macro_objects(self):
        """Inicializa objetos macroscópicos (arranha-céus, carros, pessoas)"""
        
        # 3 Arranha-céus
        skyscraper_purposes = ['Comercial', 'Residencial', 'Misto']
        skyscraper_fuels = ['Elétrico', 'Solar', 'Geotérmico']
        
        for i in range(3):
            pos = np.array([
                np.random.uniform(-self.cube_size/3, self.cube_size/3),
                np.random.uniform(-self.cube_size/3, self.cube_size/3),
                0
            ])
            
            height = np.random.uniform(50, 100)
            size = np.array([20, 20, height])
            
            oct_pattern = self._generate_octagonal_pattern(3)
            
            self.macro_objects.append(
                MacroObject(
                    'skyscraper',
                    pos,
                    size,
                    skyscraper_purposes[i],
                    skyscraper_fuels[i],
                    np.random.uniform(0.3, 0.6),
                    oct_pattern
                )
            )
        
        # 3 Carros
        car_purposes = ['Transporte', 'Lazer', 'Trabalho']
        car_fuels = ['Gasolina', 'Elétrico', 'Hidrogênio']
        
        for i in range(3):
            pos = np.array([
                np.random.uniform(-self.cube_size/2, self.cube_size/2),
                np.random.uniform(-self.cube_size/2, self.cube_size/2),
                1
            ])
            
            size = np.array([4, 2, 1.5])
            oct_pattern = self._generate_octagonal_pattern(6)
            
            self.macro_objects.append(
                MacroObject(
                    'car',
                    pos,
                    size,
                    car_purposes[i],
                    car_fuels[i],
                    np.random.uniform(0.4, 0.7),
                    oct_pattern
                )
            )
        
        # 3 Pessoas
        person_purposes = ['Trabalhar', 'Estudar', 'Lazer']
        person_fuels = ['Alimentos', 'Oxigênio', 'Água']
        
        for i in range(3):
            pos = np.array([
                np.random.uniform(-self.cube_size/2, self.cube_size/2),
                np.random.uniform(-self.cube_size/2, self.cube_size/2),
                1.8
            ])
            
            size = np.array([0.6, 0.6, 1.8])
            oct_pattern = self._generate_octagonal_pattern(9)
            
            self.macro_objects.append(
                MacroObject(
                    'person',
                    pos,
                    size,
                    person_purposes[i],
                    person_fuels[i],
                    np.random.uniform(0.5, 0.8),
                    oct_pattern
                )
            )
    
    def _generate_octagonal_pattern(self, power: int) -> List[float]:
        """Gera padrão octagonal elevado à potência especificada"""
        pattern = []
        for i in range(8):  # 8 lados do octágono
            base = (i * 2 * math.pi) / 8
            # Elevação cúbica, sextica e nonica
            if power == 3:
                val = math.pow(math.sin(base), 3) + math.pow(math.cos(base), 3)
            elif power == 6:
                val = math.pow(math.sin(base), 6) + math.pow(math.cos(base), 6)
            elif power == 9:
                val = math.pow(math.sin(base), 9) + math.pow(math.cos(base), 9)
            else:
                val = math.sin(base) + math.cos(base)
            
            # Aplicar proporção áurea
            val *= self.PHI
            pattern.append(val)
        return pattern
    
    def calculate_unipotent_field(self):
        """Calcula campo unipotente baseado em interações matemáticas"""
        field = np.zeros((10, 10, 10))
        
        # Mapear posições para grade 10x10x10
        for particle in self.particles:
            idx = ((particle.position + self.cube_size/2) / self.cube_size * 9).astype(int)
            idx = np.clip(idx, 0, 9)
            
            # Contribuição quântica
            quantum_contrib = particle.spin * particle.entropy_state
            
            # Contribuição octagonal
            oct_contrib = sum(self._generate_octagonal_pattern(3)) / 8
            
            field[idx[0], idx[1], idx[2]] += quantum_contrib + oct_contrib
        
        # Adicionar contribuição dos objetos macro
        for obj in self.macro_objects:
            idx = ((obj.position + self.cube_size/2) / self.cube_size * 9).astype(int)
            idx = np.clip(idx, 0, 9)
            
            pattern_sum = sum(obj.octagonal_pattern) / len(obj.octagonal_pattern)
            field[idx[0], idx[1], idx[2]] += obj.entropy_level * pattern_sum * self.PHI
        
        self.entropy_field = field
        self.unipotent_state = np.mean(np.abs(field))
        
        # Atualizar esteira octagonal
        oct_value = self._calculate_octagonal_estela()
        self.octagonal_estela.append(oct_value)
        if len(self.octagonal_estela) > 100:
            self.octagonal_estela.pop(0)
    
    def _calculate_octagonal_estela(self) -> float:
        """Calcula valor da esteira octagonal"""
        if not self.particles:
            return 0.0
        
        # Combinação matemática complexa
        total = 0.0
        for power in self.OCT_POWER:
            for i in range(min(8, len(self.particles))):
                angle = (i * 2 * math.pi) / 8
                # Elevação às potências 3, 6 e 9
                if power == 3:
                    total += math.pow(math.sin(angle), 3) * self.PHI
                elif power == 6:
                    total += math.pow(math.sin(angle), 6) * math.pow(self.PHI, 2)
                elif power == 9:
                    total += math.pow(math.sin(angle), 9) * math.pow(self.PHI, 3)
        
        return total / (len(self.OCT_POWER) * 8)
    
    def apply_mathematical_influence(self, influence_matrix: np.ndarray):
        """Aplica influência matemática ao sistema"""
        if influence_matrix.shape != (3, 3):
            raise ValueError("Matriz de influência deve ser 3x3")
        
        # Aplicar transformação aos objetos macro
        for obj in self.macro_objects:
            # Transformação de posição
            obj.position = influence_matrix @ obj.position
            
            # Transformação de padrão octagonal
            for i in range(len(obj.octagonal_pattern)):
                if i < 3:
                    obj.octagonal_pattern[i] *= influence_matrix[i % 3, i % 3]
            
            # Atualizar entropia baseada na transformação
            obj.entropy_level = np.clip(
                obj.entropy_level * np.mean(influence_matrix),
                0.0, 1.0
            )
    
    def simulate_step(self, steps: int = 1):
        """Executa passos de simulação"""
        for _ in range(steps):
            # Atualizar partículas
            for particle in self.particles:
                # Movimento baseado em física quântica modificada
                noise = np.random.randn(3) * 0.01
                particle.velocity += noise
                particle.position += particle.velocity
                
                # Manter dentro do cubo
                particle.position = np.clip(
                    particle.position,
                    -self.cube_size/2,
                    self.cube_size/2
                )
                
                # Atualizar estado de entropia
                particle.entropy_state += np.random.uniform(-0.01, 0.01)
                particle.entropy_state = np.clip(particle.entropy_state, 0, 1)
            
            # Calcular campo unipotente
            self.calculate_unipotent_field()
    
    def generate_visualization(self, save_path: str = None):
        """Gera visualização 3D do sistema"""
        fig = plt.figure(figsize=(15, 10))
        
        # 1. Visualização 3D das partículas e objetos
        ax1 = fig.add_subplot(231, projection='3d')
        
        # Plot partículas
        colors = {'electron': 'blue', 'proton': 'red', 'neutron': 'green'}
        for particle in self.particles[:200]:  # Limitar para visualização
            ax1.scatter(
                particle.position[0],
                particle.position[1],
                particle.position[2],
                c=colors.get(particle.particle_type, 'gray'),
                s=10,
                alpha=0.6
            )
        
        # Plot objetos macro
        for obj in self.macro_objects:
            color = 'black' if obj.obj_type == 'skyscraper' else \
                   'orange' if obj.obj_type == 'car' else 'purple'
            ax1.scatter(
                obj.position[0],
                obj.position[1],
                obj.position[2],
                c=color,
                s=obj.size[0] * 50,
                marker='s' if obj.obj_type == 'skyscraper' else 'o',
                label=obj.obj_type
            )
        
        ax1.set_title('Sistema C2: Partículas e Objetos')
        ax1.set_xlabel('X')
        ax1.set_ylabel('Y')
        ax1.set_zlabel('Z')
        
        # 2. Campo de entropia
        ax2 = fig.add_subplot(232)
        im = ax2.imshow(self.entropy_field.mean(axis=2), cmap='hot')
        plt.colorbar(im, ax=ax2)
        ax2.set_title('Campo de Entropia Unipotente')
        
        # 3. Esteira octagonal
        ax3 = fig.add_subplot(233)
        ax3.plot(self.octagonal_estela)
        ax3.set_title('Esteira Octagonal')
        ax3.set_xlabel('Passo')
        ax3.set_ylabel('Valor')
        
        # 4. Distribuição de entropia
        ax4 = fig.add_subplot(234)
        entropy_values = [p.entropy_state for p in self.particles[:500]]
        ax4.hist(entropy_values, bins=30, alpha=0.7)
        ax4.set_title('Distribuição de Entropia')
        ax4.set_xlabel('Entropia')
        ax4.set_ylabel('Frequência')
        
        # 5. Padrões octagonais
        ax5 = fig.add_subplot(235)
        for i, obj in enumerate(self.macro_objects[:3]):
            ax5.plot(obj.octagonal_pattern, label=f'Obj {i+1}')
        ax5.set_title('Padrões Octagonais')
        ax5.legend()
        
        # 6. Estado Unipotente
        ax6 = fig.add_subplot(236)
        categories = ['Skyscrapers', 'Cars', 'People']
        values = [
            sum(1 for o in self.macro_objects if o.obj_type == 'skyscraper'),
            sum(1 for o in self.macro_objects if o.obj_type == 'car'),
            sum(1 for o in self.macro_objects if o.obj_type == 'person')
        ]
        ax6.bar(categories, values)
        ax6.set_title('Objetos por Tipo')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        
        return fig
    
    def generate_report(self) -> dict:
        """Gera relatório completo do sistema"""
        report = {
            'system_name': 'C2 Entropy Focus System',
            'timestamp': datetime.now().isoformat(),
            'cube_size': self.cube_size,
            'num_particles': self.num_particles,
            'unipotent_state': float(self.unipotent_state),
            'entropy_field_mean': float(np.mean(self.entropy_field)),
            'entropy_field_std': float(np.std(self.entropy_field)),
            'octagonal_estela_length': len(self.octagonal_estela),
            'octagonal_estela_mean': float(np.mean(self.octagonal_estela)) if self.octagonal_estela else 0.0,
            'particle_distribution': {},
            'macro_objects_summary': [],
            'mathematical_constants': {
                'phi': self.PHI,
                'oct_ratio': self.OCT_RATIO,
                'oct_powers': self.OCT_POWER
            }
        }
        
        # Distribuição de partículas
        for p_type in ['electron', 'proton', 'neutron']:
            count = sum(1 for p in self.particles if p.particle_type == p_type)
            report['particle_distribution'][p_type] = count
        
        # Resumo de objetos macro
        for obj in self.macro_objects:
            report['macro_objects_summary'].append({
                'type': obj.obj_type,
                'purpose': obj.purpose,
                'fuel': obj.fuel_type,
                'entropy': float(obj.entropy_level),
                'pattern_mean': float(np.mean(obj.octagonal_pattern))
            })
        
        return report
    
    def save_encrypted_report(self, filename: str = 'c2_report.enc'):
        """Salva relatório criptografado"""
        report = self.generate_report()
        encrypted = self.encrypt_report(report)
        
        with open(filename, 'w') as f:
            f.write(encrypted)
        
        print(f"Relatório criptografado salvo como: {filename}")
        print(f"Chave criptográfica: {self.crypto_key}")
        
        # Também salvar versão não criptografada para referência
        with open('c2_report_decrypted.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        return encrypted

# Função principal de demonstração
def demonstrate_c2_system():
    """Demonstração completa do sistema C2"""
    
    print("=" * 60)
    print("SISTEMA C2 - CRIAÇÃO DE ENTROPIA POR FOCO PROPOSITAL")
    print("=" * 60)
    
    # Inicializar sistema
    c2 = EntropyFocusC2(cube_size=200.0, num_particles=500)
    
    print("1. Inicializando partículas quânticas...")
    c2.initialize_particles()
    
    print("2. Inicializando objetos macroscópicos...")
    c2.initialize_macro_objects()
    
    print("3. Calculando campo unipotente inicial...")
    c2.calculate_unipotent_field()
    
    print("4. Executando simulação (10 passos)...")
    c2.simulate_step(10)
    
    print("5. Aplicando influência matemática...")
    # Matriz de influência baseada em transformações octagonais
    influence_matrix = np.array([
        [math.cos(math.pi/4), -math.sin(math.pi/4), 0],
        [math.sin(math.pi/4), math.cos(math.pi/4), 0],
        [0, 0, c2.PHI]
    ])
    c2.apply_mathematical_influence(influence_matrix)
    
    print("6. Executando mais passos de simulação...")
    c2.simulate_step(20)
    
    print("7. Gerando visualização...")
    fig = c2.generate_visualization('c2_simulation.png')
    
    print("8. Gerando relatório criptografado...")
    encrypted = c2.save_encrypted_report()
    
    print("\n" + "=" * 60)
    print("RESUMO DO SISTEMA:")
    print(f"Estado Unipotente: {c2.unipotent_state:.6f}")
    print(f"Média do Campo de Entropia: {np.mean(c2.entropy_field):.6f}")
    print(f"Comprimento da Esteira: {len(c2.octagonal_estela)}")
    print(f"Objetos no Sistema: {len(c2.macro_objects)}")
    print("=" * 60)
    
    # Mostrar visualização
    plt.show()
    
    return c2, encrypted

# Exemplo de matriz de influência personalizada
def create_custom_influence_matrix():
    """Cria matriz de influência matemática personalizada"""
    # Matriz baseada em geometria octagonal elevada
    matrix = np.zeros((3, 3))
    
    for i in range(3):
        for j in range(3):
            angle = (i + j) * math.pi / 4  # Ângulo octagonal
            power = 3 * (i + 1)  # Potências 3, 6, 9
            matrix[i, j] = math.pow(math.sin(angle), power / 3)
    
    # Normalizar
    matrix /= np.linalg.norm(matrix)
    
    return matrix

# Interface de linha de comando
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Sistema C2 de Entropia por Foco Proposital')
    parser.add_argument('--particles', type=int, default=500, help='Número de partículas')
    parser.add_argument('--size', type=float, default=200.0, help='Tamanho do cubo')
    parser.add_argument('--steps', type=int, default=30, help='Passos de simulação')
    parser.add_argument('--visualize', action='store_true', help='Mostrar visualização')
    parser.add_argument('--report', action='store_true', help='Gerar relatório')
    
    args = parser.parse_args()
    
    # Executar demonstração
    if args.visualize or args.report:
        c2_system, encrypted_report = demonstrate_c2_system()
        
        print("\nSistema C2 inicializado com sucesso!")
        print(f"Arquivos gerados:")
        print(f"  - c2_simulation.png (visualização)")
        print(f"  - c2_report.enc (relatório criptografado)")
        print(f"  - c2_report_decrypted.json (relatório em texto claro)")
